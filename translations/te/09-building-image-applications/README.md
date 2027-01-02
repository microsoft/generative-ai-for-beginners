# చిత్రాల సృష్టి దరఖాస్తులను నిర్మించడం

[![చిన్న చిత్రాల సృష్టి దరఖాస్తులు](../../../translated_images/te/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMల వద్ద పాఠ్య సృష్టి తప్ప ఇంకొకటి ఉంటుంది. మీరు పాఠ్య వివరణల నుండి కూడా చిత్రాలు సృష్టించవచ్చు. చిత్రాలు ఒక నిర్దిష్ట రూపంలో మెడికల్ టెక్నాలజీ, నిర్మాణం, పర్యటన, గేమ్ డెవలప్‌మెంట్, మార్కెటింగ్ మరియు మరెన్నో రంగాలలో ఉపయోగకరంగా ఉంటాయి. ఈ పాఠంలో మనం ఈ రోజరి **GPT Image** మోడల్స్ ను పరిశీలించి, చిత్రాల సృష్టి యాప్ ను నిర్మించబోతున్నాము.

## పరిచయం

చిత్రాల సృష్టి ఒక సహజ-భాషా సంకేతాన్ని చిత్రంగా మార్చుతుంది. ఈ పాఠంలో మనం **`gpt-image`** కుటుంబం నుండి మోడల్స్ తో పని చేస్తాము, ఇవి ఇప్పుడు **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** మరియు OpenAI వేదికపై అందుబాటులో ఉన్న తాజా తరహా చిత్ర మోడల్స్. ఈ మోడల్స్ పాత DALL·E మోడల్స్ (DALL·E 2/3 లెగసీ) కు ప్రత్యామ్నాయంగా ఉన్నాయి.

పాఠం అంతటా మనం ఒక కల్పిత స్టార్టప్, **Edu4All** పై దృష్టి సారిస్తాము, ఇది లెర్నింగ్ సాధనాలను అభివృద్ధి చేస్తుంది. వారి టీమ్ అసైన్‌మెంట్లకు మరియు అధ్యయన పదార్థాలకు ఇలస్ట్రేషన్లను సృష్టించాలనుకుంటోంది.

## నేర్చుకునే లక్ష్యాలు

ఈ పాఠం ముగింపులో మీరు:  

- చిత్రాల సృష్టి అంటే ఏమిటి, ఇది ఎక్కడ ఉపయోగపడుతుంది అని వివరించడం.  
- `gpt-image` మోడల్ కుటుంబాన్ని అర్థం చేసుకోవడం మరియు ఇది లెగసీ DALL·E మోడల్స్ నుండి ఎలా భిన్నమైందో తెలుసుకోవడం.  
- Python (మరియు TypeScript / .NET) లో చిత్రాల సృష్టి యాప్ ను నిర్మించడం.  
- చిత్రాలను మార్చడం, మరియు సేఫ్టీ గార్డ్రైల్‌లు మాప్రొంప్ట్స్ తో ఎలా వర్తించవచ్చో తెలుసుకోవడం.  

## చిత్రాల సృష్టి అంటే ఏమిటి?

చిత్రాల సృష్టి మోడల్స్ టెక్స్ట్ ప్రాంప్ట్ నుండి చిత్రాలు ఉత్పత్తి చేస్తాయి. ఆధునిక మోడల్స్ వంటి `gpt-image` ట్రాన్స్ఫార్మర్ + డిఫ్యూజన్ సాంకేతికతలపై నిర్మితమవడం జరిగినవి: మోడల్ శిక్షణ సమయంలో టెక్స్ట్ మరియు చిత్రాల మధ్య సంబంధాన్ని నేర్చుకుంటుంది, తర్వాత ప్రాంప్ట్ ఇచ్చిన సమయంలో, తిరిగివ్వకుండా "డెనాయిజ్" చేసి వివరణ సరిపోయిన చిత్రం తయారు చేస్తుంది.

ఇరువురు ప్రఖ్యాత చిత్ర మోడల్ కుటుంబాలు:

- **`gpt-image` (OpenAI)** - ప్రస్తుత తరం మోడల్, ఈ పాఠంలో ఉపయోగించే మోడల్. ఇది టెక్స్ట్-తరువాత చిత్ర సృష్టి మరియు చిత్ర సవరింపు (మాస్క్ తో ఇన్‌పెయింటింగ్) చేయగలదు.  
- **Midjourney** - ప్రాచుర్యంతో కూడిన తృतीय-పక్షం మోడల్, స్వంత సర్వీస్ మరియు Discord-ఆధారిత వర్క్ఫ్లో కలిగి ఉంది.  

> పాత OpenAI చిత్ర మోడల్స్ - **DALL·E 2** మరియు **DALL·E 3** - లెగసీ. DALL·E 3 కొత్త డిప్లాయ్‌మెంట్‌లకు అందుబాటులో లేదు, మరియు `create_variation` వంటి ఫీచర్లు కేవలం DALL·E 2 లో ఉన్నాయి. కొత్త అనువర్తనాలకు `gpt-image` మోడల్స్ ఉపయోగించండి.

### నేను ఏ `gpt-image` మోడల్ ని истифода చేయాలి?

**జీవితచక్ర సమీక్ష, 11 డిసెంబర్ 2026:** Python మరియు TypeScript నమూనాలు ఇప్పుడు ఉపయోగిస్తున్నాయి **`gpt-image-2.5-flare`**, క్రింద వివరించిన జనరేషన్ మరియు ఎడిటింగ్ అభ్యర్థన ఫార్మాట్‌లతో. Flare వేగవంతమైన, రోజువారీ చిత్ర ఎంపిక; ఖరీదైన గరిష్ఠ సెట్టింగ్‌కు బదులుగా మేము మీడియం నాణ్యతను ఉపయోగిస్తాము. ఈ మైగ్రేషన్ ప్రత్యక్ష OpenAI `gpt-image-2` నిలిపివేతను తొలగిస్తుంది, కానీ అది **11 జూన్ 2027 వరకు డిప్రికేషన్ ఉండదని హామీ ఇవ్వదు**. Azure మరియు ప్రత్యక్ష OpenAI వేర్వేరు షెడ్యూళ్లను కలిగి ఉన్నాయి.

| మోడల్ | గమనికలు |
| --- | --- |
| **`gpt-image-2.5-flare`** | కొత్త నమూనా ఎంపిక. Azure సాధారణ షెడ్యూల్‌లో వెర్షన్ `2026-09-09`, GA, 2027 సెప్టెంబర్ 9న పదవీ విరమణ; దాని Images API రిఫరెన్స్‌లో snapshot `2026-09-08`. ఆ తేదీలను ఒకేలా భావించకుండా, ఖచ్చితమైన డిప్లాయ్‌మెంట్ వెర్షన్ మరియు SKUని తనిఖీ చేయండి. Direct OpenAI snapshot `gpt-image-2.5-flare-2026-09-08`ను ఉపయోగిస్తుంది; తనిఖీ చేసిన షెడ్యూల్‌లో షట్‌డౌన్ ప్రకటించలేదు. ఇది ఆరు నెలల హామీ కాదు. |
| `gpt-image-2` | మునుపటి నమూనా ఎంపిక. Azure వెర్షన్ `2026-04-21` 2027 అక్టోబర్ 21న పదవీ విరమణ చేస్తుంది. Direct OpenAI దీన్ని నిలిపివేసింది; 2027 ఫిబ్రవరి 10న షట్‌డౌన్ చేస్తుంది. |
| `gpt-image-2.5-sunburst` | షెడ్యూల్‌లో ఉన్న మరో Azure GA ఎంపిక. ఈ అభ్యాసానికి అవసరం లేదు; మారడానికి ముందు దాని ఖర్చు మరియు నాణ్యతను అంచనా వేయండి. |
| `gpt-image-1.5` | Azure పదవీ విరమణ తేదీ 2027 జూన్ 16; కట్‌ఆఫ్ తర్వాత కేవలం ఐదు రోజులే ఉంది, డీప్రికేషన్ ఉండదనే హామీ కాదు. Direct OpenAI దీన్ని 2026 డిసెంబర్ 1న షట్‌డౌన్ చేసింది. |
| `gpt-image-1-mini` | Azure దీన్ని 2027 ఏప్రిల్ 7న పదవీ విరమణ చేస్తుంది; Direct OpenAI 2026 డిసెంబర్ 1న షట్‌డౌన్ చేసింది. ఈ గడువుకు ఇది ప్రత్యామ్నాయం కాదు. |
| `gpt-image-1` | Azure ప్రివ్యూ ఆఫర్ 2026 అక్టోబర్ 28న పదవీ విరమణ చేసింది. దీన్ని డిప్లాయ్ చేయవద్దు. |

Azure, Flare గురించి v1 [జనరేషన్ ఎండ్‌పాయింట్](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) మరియు [ఎడిటింగ్ ఎండ్‌పాయింట్](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). రెండూ అంగీకరిస్తాయి `1024x1024`, `quality="medium"` మరియు `output_format="png"` మరియు base64 ఇమేజ్ డేటాను అందిస్తాయి. పాత `response_format` పారామీటర్‌ను పంపవద్దు. ఈ [OpenAI మోడల్ కార్డ్](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) నేరుగా OpenAI స్నాప్‌షాట్‌లో జనరేషన్, ఎడిటింగ్ మరియు ఇన్‌పెయింటింగ్‌కు మద్దతు ఉందని నిర్ధారిస్తుంది.

ప్రొవిజనింగ్‌కు ముందు, ఈ [ప్రొవైడర్ జీవితచక్ర సమీక్ష](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)ను పూర్తి చేయండి, ఇందులో కొత్త కస్టమర్లకు సంబంధించిన వాడుక నిలిపివేత తేదీలు, ప్రాంతీయ లభ్యత మరియు ఖర్చు ఉన్నాయి. API ఫార్మాట్‌లను డాక్యుమెంటేషన్ మరియు ఆఫ్‌లైన్ పరీక్షలతో సరిపోల్చి తనిఖీ చేశారు; లైవ్ ఇమేజ్ డిప్లాయ్‌మెంట్‌తో కాదు.

**ఈ సమీక్ష వ్యవధిలో లైవ్ ల్యాబ్ ఇంకా నిలిచిపోయి ఉంది.** Flare ఎంట్రీ ఏదీ
తనిఖీ చేసిన టెస్ట్ రిసోర్స్ ప్రాంతీయ కేటలాగ్‌లో లభించలేదు, అలాగే ఏ ఇమేజ్ మోడల్ కూడా
మోహరించబడలేదు. Direct OpenAI యొక్క ఇమేజ్ విధానం కనీసం మూడు నెలల రిటైర్మెంట్ నోటీసును అందిస్తుంది
ఆరు నెలలు కాదు. దిగువ సూచనలు జనరేషన్ మరియు
ఎడిటింగ్ అభ్యాసాన్ని విడిగా ఆమోదించబడిన డిప్లాయ్‌మెంట్ కోసం అలాగే ఉంచుతాయి; మాక్ PNG బైట్లు ఏవీ
లేదా Foundry Local టెక్స్ట్ జనరేషన్ ఈ ఇమేజ్ ల్యాబ్‌ను ధృవీకరించవు.

> **ముఖ్యమైనది:** `gpt-image` మోడల్స్ ఉత్పత్తి చేసిన చిత్రాన్ని **base64** (`b64_json`) రూపంలో ఇస్తాయి, URL రూపంలో కాక. మీ కోడ్ base64 స్ట్రింగ్ ను బైట్లుగా డీకోడ్ చేసి సేవ్ చేస్తుంది - చిత్ర URL లేకుండా.

## సెటప్

మీరు సాంపిల్స్ ను **Azure OpenAI in Microsoft Foundry** (`aoai-*` సాంపిల్స్) లేదా **OpenAI వేదిక** (`oai-*` సాంపిల్స్) పై నడపవచ్చు.

### 1. ఒక మోడల్ క్రియేట్ చేసి డిప్లాయ్ చేయండి

Azure కోసం, ఒక `gpt-image-2.5-flare` పైన పేర్కొన్న ఖచ్చితమైన వెర్షన్, ప్రాంతం, జీవితచక్రాన్ని తనిఖీ చేసిన తర్వాత డిప్లాయ్‌మెంట్‌ను ఎంచుకోండి. దీన్ని ఉపయోగించండి [వనరును సృష్టించే మార్గదర్శిని](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) మీ వద్ద ఇప్పటికే అనుకూలమైన వనరు లేకపోతే. నేరుగా OpenAI కోసం, దీనికి ప్రాప్యత ఉందని నిర్ధారించండి `gpt-image-2.5-flare-2026-09-08`. చిత్ర అభ్యర్థనలకు ఛార్జీలు వర్తిస్తాయి; నేరుగా OpenAI స్క్రిప్ట్ ఒక జనరేషన్ అభ్యర్థనను, ఒక ఎడిటింగ్ అభ్యర్థనను చేస్తుంది.

### 2. మీ `.env` కాన్ఫిగర్ చేయండి

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ఈ విలువలను **డిప్లాయ్‌మెంట్‌లు** లోని మీ రిసోర్స్‌ పేజీలో [Foundry పోర్టల్](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)లో కనుగొనండి. ఇమేజ్ డిప్లాయ్‌మెంట్‌ను వీటి నుంచి వేరుగా ఉంచండి `AZURE_OPENAI_DEPLOYMENT`ను ఇతర పాఠాలు టెక్స్ట్ కోసం ఉపయోగిస్తాయి. స్వతంత్ర Azure స్క్రిప్ట్‌లు మరియు TypeScript యాప్‌లు ఇప్పటికే ఉన్న ఇమేజ్-మాత్రమే సెటప్‌ల కోసం పాత వేరియబుల్‌ను ప్రత్యామ్నాయంగా ఇప్పటికీ అంగీకరిస్తాయి.

నేరుగా OpenAI కోసం, సెట్ చేయండి `OPENAI_API_KEY`. స్క్రిప్ట్ డిఫాల్ట్‌గా తేదీతో గుర్తించిన Flare స్నాప్‌షాట్‌ను ఉపయోగిస్తుంది; సెట్ చేయండి `OPENAI_IMAGE_MODEL` మరొక అనుకూలమైన, లైఫ్‌సైకిల్ సమీక్షకు లోనైన ఇమేజ్ మోడల్‌ను ఉద్దేశపూర్వకంగా ఎంచుకున్నప్పుడు మాత్రమే.

### 3. లైబ్రరీలు ఇన్‌స్టాల్ చేయండి

ఒక `requirements.txt` సృష్టించండి:

```text
python-dotenv
openai
pillow
```

తర్వాత ఒక వర్చువల్ ఎన్విరాన్‌మెంట్ సృష్టించి యాక్టివేట్ చేసి, ఇన్‌స్టాల్ చేయండి:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## యాప్ ను నిర్మించండి

క్రింది కోడ్ తో `app.py` సృష్టించండి. ఇది ఒక చిత్రం సృష్టించి PNG గా సేవ్ చేస్తుంది.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py` తో నడపండి. మీరు `images/` క్రింద ఒక PNG సేవ్ చేయబడినదనిపిస్తారు.

> ప్రతి `images.generate` కాల్ ఒకే ప్రాంప్ట్ కు వేరియేషన్ ఉన్న చిత్రాన్ని ఉత్పత్తి చేస్తుంది - చిత్రం మోడల్స్ `temperature` పారా మీటర్ తీసుకోవు (దీని వాడకం టెక్స్ట్-సృష్టి నియంత్రణకు). వైవిధ్యాన్ని పొందడానికి మళ్ళీ API పిలవండి; వైవిధ్యాన్ని తగ్గించేందుకు ప్రాంప్ట్ మరింత ప్రత్యేకంగా చేయండి.

## చిత్రాలను సవరించడం

`gpt-image` మోడల్‌లు **సవరించగలవు** ఇప్పటికే ఉన్న చిత్రాన్ని: చిత్రాన్ని అందించండి, ఐచ్ఛిక **మాస్క్‌ను** (మార్చాల్సిన ప్రాంతాన్ని సూచించేది), మరియు మార్పును వివరించే ప్రాంప్ట్‌ను అందించండి. జనరేషన్‌లాగే, సవరణలు base64 రూపంలో తిరిగి ఇవ్వబడతాయి. మాస్క్ తప్పనిసరిగా 4 MB కంటే చిన్న PNG అయి ఉండాలి, ఇన్‌పుట్ చిత్రానికి సమాన కొలతలు కలిగి ఉండాలి, అలాగే మార్చాల్సిన ప్రాంతానికి పారదర్శక పిక్సెల్‌లను ఉపయోగించాలి.

లాంజ్ చిత్రాన్ని మరియు దానికి సరిపోలే మాస్క్‌ను ఉపయోగించడానికి ఈ ఉదాహరణను పాఠం డైరెక్టరీ నుంచి అమలు చేయండి లో `images/`. ఇది జనరేషన్ ఉదాహరణలో ఉన్న అదే క్లయింట్ మరియు డిప్లాయ్‌మెంట్‌ను ఉపయోగిస్తుంది. ఉపయోగించండి `images.edit`, పాతబడిన DALL-E `images.create_variation` ఆపరేషన్‌ను కాదు.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/te/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/te/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/te/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## మెటాప్రాంప్ట్స్ తో సరిచూడకులు ఏర్పాటు చేయడం

ఒకసారి మీరు చిత్రాలు సృష్టించగలిగాక, మీ యాప్ అసురక్షిత లేదా బ్రాండ్‌కు అనుకూలం కాని విషయం ఉత్పత్తి చేయకుండా గార్డ్రైల్‌లు అవసరం. **మెటాప్రాంప్ట్** అనగా, మోడల్ అవుట్పుట్‌ను పరిమితం చేయడానికి యూజర్ ప్రాంప్ట్ ముందు జత చేసే పాఠ్యం.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` ను client.images.generate(...) కు రంపిణీ చేయండి
```

ఇపుడు ప్రతి చిత్రం మెటాప్రాంప్ట్ ద్వారా నియంత్రితమైన పరిమితులలో తయారవుతుంది. దీన్ని Microsoft Foundryలో లోపల ఉన్న భద్రతా ఫిల్టర్స్ తో కలిపి ఉపయోగించండి.

## అసైన్‌మెంట్ - విద్యార్థులను సహాయపడుదాం

Edu4All విద్యార్థులకు వారి అసెస్మెంట్‌ల కోసం చిత్రాలు కావాలి. మీరు **స్మారకచిహ్నాలు** (ఏ స్మారకచిహ్నాలు మీరు ఎంచుకోవచ్చు) సంఘటిత, సృజనాత్మక వాతావరణాలలో ఉంచిన చిత్రాలు ఉత్పత్తి చేసే యాప్ ని నిర్మించండి - ఉదాహరణకు, ఒక ప్రసిద్ధ ల్యాండ్‌మార్క్ సూర్యాస్తమయంలో, అందులో ఒక చిన్న పిల్ల పిల్లాడి చూపుతో.

స్వయంగా ప్రయత్నించి, తరువాత సూచిత పరిష్కారాలతో సరిపోల్చండి:

- **Python (Azure) పరిష్కారం:** మీ పనిని దీనితో పోల్చండి [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) యాప్:** పూర్తి జనరేషన్ ఉదాహరణను ఇక్కడ చూడండి [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) యాప్:** నేరుగా OpenAI ఉదాహరణను ఇక్కడ చూడండి [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) యాప్:** చూడండి [చిత్రం-జనరేషన్ ప్రాజెక్ట్](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) నోట్‌బుక్:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) దీని పాత SDK మార్గాన్ని అలాగే ఉంచుతుంది. ఈ మైగ్రేషన్ కోసం దీని Flare అభ్యర్థన ఒప్పందం మరియు రన్‌టైమ్‌ను ఇంకా ధృవీకరించాలి; Python లేదా TypeScript v1 ఉదాహరణను ఉపయోగించండి.

మార్గదర్శక అభ్యాసం కోసం, నోట్‌బుక్‌లతో సాధన చేయండి [Python ఫోల్డర్‌లో](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure కోసం లేదా `oai-assignment.ipynb` OpenAI కోసం.

## అద్భుతమైన పని! మీ అభ్యాసం కొనసాగించండి

ఈ పాఠం పూర్తి చేసిన తర్వాత, మా [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ను పరిశీలించి మీ గెనరేటివ్ AI జ్ఞానాన్ని మరింత పెంచుకోండి!

పాఠం 10 కు వెళ్లి మీ అభ్యాసాన్ని కొనసాగించండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->