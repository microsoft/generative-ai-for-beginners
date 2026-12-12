# LLM ప్రొవైడర్‌ను ఎంచుకోవడం & కాన్ఫిగర్ చేయడం 🔑

అసైన్‌మెంట్‌లు **కూడా** ఒకటి లేదా అంతకంటే ఎక్కువ పెద్ద భాషా నమూనా (LLM) డిప్లాయ్‌మెంట్‌లతో పనిచేసేలా OpenAI, Azure లేదా Hugging Face వంటి మద్దతు ఉన్న సేవా ప్రొవైడర్ ద్వారా సెటప్ చేయవచ్చు. ఇవి _హోస్ట్ చేసిన ఎండ్‌పాయింట్‌ను_ (API) సరైన ఆధారాలతో ప్రోగ్రామాటిక్‌గా యాక్సెస్ చేయవచ్చు (API కీ లేదా టోకెన్). ఈ కోర్సులో, మేము ఈ ప్రొవైడర్‌ల గురించి చర్చిస్తాము:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ప్రధాన GPT సిరీస్‌తో సహా విభిన్న మోడళ్లతో.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) ఎంటర్‌ప్రైజ్ అవసరాలకు ప్రాధాన్యతనిస్తూ OpenAI మోడళ్ల కోసం
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft తదితర సంస్థల మోడళ్ల కోసం; ఎండ్‌పాయింట్ మద్దతు ఇచ్చే మేరకు Microsoft Entra ID లేదా రిసోర్స్ API కీతో ప్రామాణీకరణ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ఓపెన్ సోర్స్ మోడళ్లు మరియు ఇన్‌ఫరెన్స్ సర్వర్ కోసం
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) లేదా [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) క్లౌడ్ సబ్‌స్క్రిప్షన్ అవసరం లేకుండా, మీ స్వంత పరికరంలో మోడళ్లను పూర్తిగా ఆఫ్‌లైన్‌లో నడపాలనుకుంటే

**ఈ అభ్యాసాల కోసం మీరు మీ స్వంత ఖాతాలను ఉపయోగించాలి**. అసైన్‌మెంట్‌లు ఐచ్ఛికం. కాబట్టి మీ ఆసక్తిని బట్టి ఒకటి, అన్నీ లేదా ఏ ప్రొవైడర్‌నూ సెటప్ చేయకూడదని ఎంచుకోవచ్చు. సైన్-అప్‌కు కొన్ని సూచనలు:

| సైన్-అప్ | ధర | API కీ | ప్లేగ్రౌండ్ | వ్యాఖ్యలు |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ధరలు](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ప్రాజెక్ట్ ఆధారితం](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [కోడ్ అవసరం లేదు, వెబ్](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | బహుళ మోడళ్లు అందుబాటులో ఉన్నాయి |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ధరలు](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK త్వరిత ప్రారంభం](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio త్వరిత ప్రారంభం](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [యాక్సెస్ కోసం ముందుగానే దరఖాస్తు చేయాలి](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ధరలు](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ప్రాజెక్ట్ సెటప్](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry ప్లేగ్రౌండ్](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure సబ్‌స్క్రిప్షన్ అవసరం; మోడల్/టూల్ ఛార్జీలు, ట్రయల్ అర్హత మరియు కోటాలను తనిఖీ చేయండి |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ధరలు](https://huggingface.co/pricing) | [యాక్సెస్ టోకెన్‌లు](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatలో పరిమిత సంఖ్యలో మోడళ్లు ఉన్నాయి](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ఉచితం (మీ పరికరంలో నడుస్తుంది) | అవసరం లేదు | [లోకల్ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | పూర్తిగా ఆఫ్‌లైన్; OpenAI-అనుకూల ఎండ్‌పాయింట్ |
| | | | | |

వేర్వేరు ప్రొవైడర్‌లతో ఉపయోగించడానికి ఈ రిపాజిటరీని _కాన్ఫిగర్_ చేయడానికి దిగువ సూచనలను అనుసరించండి. నిర్దిష్ట ప్రొవైడర్ అవసరమయ్యే అసైన్‌మెంట్‌ల ఫైల్ పేరులో ఈ ట్యాగ్‌లలో ఒకటి ఉంటుంది:

- `aoai` - Azure OpenAI ఎండ్‌పాయింట్, కీ అవసరం
- `oai` - OpenAI ఎండ్‌పాయింట్, కీ అవసరం
- `hf` - Hugging Face టోకెన్ అవసరం
- `githubmodels` - పాత ఫైల్‌నేమ్ ప్రిఫిక్స్; తరలించిన ఈ నమూనాలకు Microsoft Foundry Models ఎండ్‌పాయింట్, కీ అవసరం

మీరు ఒకటి, ఏదీ లేదా అన్ని ప్రొవైడర్‌లను కాన్ఫిగర్ చేయవచ్చు. అవసరమైన ఆధారాలు లేని సంబంధిత అసైన్‌మెంట్‌లు కేవలం ఎర్రర్‌ను చూపిస్తాయి.

## ఫైల్‌ను `.env` సృష్టించండి

మీరు ఇప్పటికే పై సూచనలను చదివి, సంబంధిత ప్రొవైడర్‌తో సైన్ అప్ చేసి, అవసరమైన ప్రామాణీకరణ ఆధారాలను పొందారని మేము భావిస్తున్నాము (API_KEY లేదా టోకెన్). Azure OpenAI విషయంలో, Azure OpenAI Service యొక్క చెల్లుబాటు అయ్యే డిప్లాయ్‌మెంట్ కూడా మీ వద్ద ఉందని మేము భావిస్తున్నాము (ఎండ్‌పాయింట్) చాట్ పూర్తి చేయడానికి కనీసం ఒక GPT మోడల్ డిప్లాయ్ చేయబడి ఉండాలి.

తదుపరి దశగా, మీ **స్థానిక ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను** ఈ విధంగా కాన్ఫిగర్ చేయండి:

1. రూట్ ఫోల్డర్‌లో `.env.copy` ఈ తరహా కంటెంట్ ఉండే ఫైల్‌ను చూడండి:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ఆ ఫైల్‌ను `.env` దీనికి కాపీ చేయండి. దిగువ కమాండ్‌ను ఉపయోగించండి. ఈ ఫైల్ _gitignore ద్వారా మినహాయించబడింది_, కాబట్టి రహస్య సమాచారం సురక్షితంగా ఉంటుంది.

   ```bash
   cp .env.copy .env
   ```

3. విలువలను నమోదు చేయండి (కుడి వైపున ఉన్న ప్లేస్‌హోల్డర్‌లను భర్తీ చేసి `=`) తదుపరి విభాగంలో వివరించిన విధంగా.

4. (ఒక ఎంపిక) మీరు GitHub Codespaces ఉపయోగిస్తే, ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను ఈ రిపాజిటరీకి అనుసంధానించిన _Codespaces సీక్రెట్‌లుగా_ సేవ్ చేసుకునే అవకాశం ఉంది. అలా చేస్తే, స్థానిక .env ఫైల్‌ను సెటప్ చేయాల్సిన అవసరం ఉండదు. **అయితే, ఈ ఎంపిక GitHub Codespaces ఉపయోగించినప్పుడే పనిచేస్తుందని గమనించండి.** దానికి బదులుగా Docker Desktop ఉపయోగిస్తే, మీరు .env ఫైల్‌ను సెటప్ చేయాల్సి ఉంటుంది.

## ఫైల్‌ను `.env` నింపండి

వేరియబుల్ పేర్లు దేనిని సూచిస్తాయో అర్థం చేసుకోవడానికి వాటిని త్వరగా చూద్దాం:

| వేరియబుల్  | వివరణ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ఇది మీ ప్రొఫైల్‌లో సెటప్ చేసిన వినియోగదారు యాక్సెస్ టోకెన్ |
| OPENAI_API_KEY | ఇది Azure కాని OpenAI ఎండ్‌పాయింట్‌ల కోసం సేవను ఉపయోగించడానికి అవసరమైన ప్రామాణీకరణ కీ |
| AZURE_OPENAI_API_KEY | ఇది ఆ సేవను ఉపయోగించడానికి అవసరమైన ప్రామాణీకరణ కీ |
| AZURE_OPENAI_ENDPOINT | ఇది Azure OpenAI రిసోర్స్‌కు డిప్లాయ్ చేసిన ఎండ్‌పాయింట్ |
| AZURE_OPENAI_DEPLOYMENT | ఇది _టెక్స్ట్ జనరేషన్_ మోడల్ డిప్లాయ్‌మెంట్ ఎండ్‌పాయింట్ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ఇది _టెక్స్ట్ ఎంబెడ్డింగ్‌ల_ మోడల్ డిప్లాయ్‌మెంట్ ఎండ్‌పాయింట్ |
| AZURE_INFERENCE_ENDPOINT | ఇది మీ Microsoft Foundry రిసోర్స్‌కు చెందిన బేస్ ఎండ్‌పాయింట్ (ఉదా. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models కోసం ఉపయోగించేది. నమూనాలు దీనికి `/openai/v1/` జోడిస్తాయి |
| AZURE_INFERENCE_CREDENTIAL | ఇది మీ Microsoft Foundry ప్రాజెక్ట్‌కు చెందిన API కీ |
| | |

గమనిక: చివరి రెండు Azure OpenAI వేరియబుల్‌లు చాట్ పూర్తి చేయడం కోసం డిఫాల్ట్ మోడల్‌ను సూచిస్తాయి (టెక్స్ట్ జనరేషన్) మరియు వెక్టర్ శోధన (ఎంబెడ్డింగ్‌ల) కోసం వరుసగా ఉంటాయి. వీటిని సెటప్ చేసే సూచనలు సంబంధిత అసైన్‌మెంట్‌లలో ఇవ్వబడతాయి.

## Azure OpenAIని కాన్ఫిగర్ చేయడం: పోర్టల్ ద్వారా

> **గమనిక:** Azure OpenAI Service ఇప్పుడు [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)లో భాగం. రిసోర్స్‌లు, డిప్లాయ్‌మెంట్‌లు ఇప్పటికీ Azure Portalలో కనిపిస్తాయి. అయితే రోజువారీ మోడల్ నిర్వహణ (డిప్లాయ్‌మెంట్‌లు, ప్లేగ్రౌండ్, పర్యవేక్షణ) ఇప్పుడు పాత స్వతంత్ర “Azure OpenAI Studio”కి బదులుగా Foundry పోర్టల్‌లో జరుగుతుంది.

Azure OpenAI ఎండ్‌పాయింట్, కీ విలువలు [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) లో కనిపిస్తాయి, కాబట్టి అక్కడి నుంచే ప్రారంభిద్దాం.

1. వెళ్లండి [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. పై క్లిక్ చేయండి **Keys and Endpoint** ఎంపికపై, సైడ్‌బార్‌లో (ఎడమవైపు ఉన్న మెనూలో).
1. క్లిక్ చేయండి **Show Keys** - అప్పుడు ఈ వివరాలు కనిపించాలి: KEY 1, KEY 2 మరియు Endpoint.
1. దీని కోసం KEY 1 విలువను ఉపయోగించండి AZURE_OPENAI_API_KEY
1. దీని కోసం Endpoint విలువను ఉపయోగించండి AZURE_OPENAI_ENDPOINT

తర్వాత, మనం డిప్లాయ్ చేసిన నిర్దిష్ట మోడళ్ల ఎండ్‌పాయింట్‌లు కావాలి.

1. క్లిక్ చేయండి **Model deployments** ఎంపికపై, సైడ్‌బార్‌లో (ఎడమవైపు ఉన్న మెనూలో) Azure OpenAI రిసోర్స్ కోసం.
1. తదుపరి పేజీలో, క్లిక్ చేయండి **Go to Microsoft Foundry portal** (లేదా **Manage Deployments**, మీ రిసోర్స్ రకాన్ని బట్టి)

ఇది మిమ్మల్ని Microsoft Foundry పోర్టల్‌కు తీసుకెళ్తుంది. అక్కడ దిగువ వివరించిన ఇతర విలువలను కనుగొంటాము.

## Azure OpenAIని కాన్ఫిగర్ చేయడం: Microsoft Foundry పోర్టల్ ద్వారా

1. వెళ్లండి [Microsoft Foundry పోర్టల్‌కు](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **మీ రిసోర్స్ నుంచి** పైన వివరించిన విధంగా.
1. క్లిక్ చేయండి **Deployments** ట్యాబ్‌పై (ఎడమవైపు సైడ్‌బార్‌లో) ప్రస్తుతం డిప్లాయ్ చేసిన మోడళ్లను చూడటానికి.
1. మీకు కావాల్సిన మోడల్ డిప్లాయ్ చేయకపోతే, ఉపయోగించండి **Deploy model** దాన్ని డిప్లాయ్ చేయడానికి [మోడల్ కేటలాగ్ నుంచి](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. మీకు ఒక _టెక్స్ట్-జనరేషన్_ మోడల్ అవసరం - మేము దీన్ని సిఫార్సు చేస్తున్నాము: **gpt-5-mini**
1. మీకు ఒక _టెక్స్ట్-ఎంబెడ్డింగ్_ మోడల్ అవసరం - మేము దీన్ని సిఫార్సు చేస్తున్నాము **text-embedding-3-small**

ఇప్పుడు ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను, ఉపయోగించిన _డిప్లాయ్‌మెంట్ పేరుకు_ అనుగుణంగా అప్‌డేట్ చేయండి. మీరు దాన్ని స్పష్టంగా మార్చకపోతే, ఇది సాధారణంగా మోడల్ పేరుతో సమానంగా ఉంటుంది. ఉదాహరణకు, మీకు ఇలా ఉండవచ్చు:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ఫైల్‌ను మార్చిన తర్వాత సేవ్ చేయడం మర్చిపోవద్దు**. ఇప్పుడు ఫైల్‌ను మూసివేసి, నోట్‌బుక్‌ను అమలు చేసే సూచనలకు తిరిగి వెళ్లవచ్చు.

## OpenAIని కాన్ఫిగర్ చేయడం: ప్రొఫైల్ ద్వారా

మీ OpenAI API కీని మీ [OpenAI ఖాతాలో](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)కనుగొనవచ్చు. మీకు ఖాతా లేకపోతే, ఖాతా తెరిచి API కీని సృష్టించవచ్చు. కీ పొందిన తర్వాత, దాన్ని `OPENAI_API_KEY` వేరియబుల్‌కు `.env` ఫైల్‌లో నమోదు చేయవచ్చు.

## Hugging Faceని కాన్ఫిగర్ చేయడం: ప్రొఫైల్ ద్వారా

మీ Hugging Face టోకెన్‌ను మీ ప్రొఫైల్‌లోని [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)విభాగంలో కనుగొనవచ్చు. వీటిని బహిరంగంగా పోస్ట్ చేయవద్దు లేదా పంచుకోవద్దు. బదులుగా, ఈ ప్రాజెక్ట్ కోసం కొత్త టోకెన్‌ను సృష్టించి, దాన్ని `.env` ఫైల్‌లోని `HUGGING_FACE_API_KEY` వేరియబుల్ కింద కాపీ చేయండి. _గమనిక:_ సాంకేతికంగా ఇది API కీ కాదు; అయితే ప్రామాణీకరణ కోసం ఉపయోగిస్తారు. పేర్లలో ఏకరూపత కోసం మేము అదే నామకరణ పద్ధతిని కొనసాగిస్తున్నాము.

## Microsoft Foundry Modelsని కాన్ఫిగర్ చేయడం: పోర్టల్ ద్వారా

> **గమనిక:** Microsoft Foundry Modelsలో బహుళ ప్రొవైడర్‌ల మోడళ్ల కేటలాగ్ ఉంది. వినియోగం తప్పనిసరిగా ఉచితం కాదు: సబ్‌స్క్రిప్షన్ బిల్లింగ్, మోడల్ ధరలు, కోటాలను తనిఖీ చేయండి. ఈ కోర్సులోని ప్రస్తుత నమూనాలు రిసోర్స్‌కు చెందిన `/openai/v1/` ఎండ్‌పాయింట్ ద్వారా ప్రామాణిక OpenAI SDKని ఉపయోగిస్తాయి.

1. వెళ్లండి [Microsoft Foundryకి](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) మరియు సృష్టించండి (లేదా తెరవండి) Foundry ప్రాజెక్ట్‌ను.
1. చూడండి [మోడల్ కేటలాగ్‌ను](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) మరియు ఉదాహరణకు ఒక మోడల్‌ను డిప్లాయ్ చేయండి `gpt-5-mini`.
1. ప్రాజెక్ట్‌లోని **Overview** పేజీలో, కాపీ చేయండి **ఎండ్‌పాయింట్‌ను** మరియు **API కీని**.
1. కీ విలువను దీని కోసం ఉపయోగించండి `AZURE_INFERENCE_CREDENTIAL` మరియు రిసోర్స్ బేస్ URLని దీని కోసం ఉపయోగించండి `AZURE_INFERENCE_ENDPOINT` మీ `.env` ఫైల్‌లో - కేవలం `https://<resource-name>.services.ai.azure.com`మాత్రమే, ఎలాంటి `/models` లేదా `/api/projects/...` ప్రత్యయం లేకుండా. నమూనాలు దీనికి `/openai/v1/` జోడించి `openai` SDKని ఉపయోగిస్తాయి. అందువల్ల, OpenAI మోడళ్లకు అదే ఎండ్‌పాయింట్ పనిచేస్తుంది (ఉదా. `gpt-5-mini`) మరియు ఇతర కేటలాగ్ మోడళ్లకూ (ఉదా. `Llama-3.3-70B-Instruct`).

### పాఠం 17: కీ అవసరం లేని ఏజెంట్ సెటప్

[పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ఉపయోగించేది **ప్రాజెక్ట్
ఎండ్‌పాయింట్‌ను**, పై ఉన్న రిసోర్స్ బేస్ URL కాదు. దీనికి Python 3.12+ (లేదా .NET 8
SDK)అవసరం; అలాగే మోడల్ డిప్లాయ్‌మెంట్, ఈ పాత్ర ఉన్న Entra గుర్తింపు అవసరం **Foundry User** పాత్ర
(గతంలో దీనిని **Azure AI User**) అని పిలిచేవారు; ఇది ఈ
సరైన పరిధిలో ఉండాలి. రిసోర్స్/డిప్లాయ్‌మెంట్ సృష్టించడానికి అదనపు అనుమతులు అవసరం.
అనుసరించండి [Foundry రిసోర్స్ త్వరిత ప్రారంభ మార్గదర్శిని](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

అమలు చేయండి `az login`, మీ సబ్‌స్క్రిప్షన్‌ను ఎంచుకుని, ఆపై పాఠం 17కి చెందిన దాన్ని కాపీ చేయండి
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) దీనిలోకి `.env` ఆ పాఠం డైరెక్టరీలో:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

కోర్సు మొత్తం ఎన్విరాన్‌మెంట్‌కు Agent Frameworkని జోడించకుండా, పాఠం కోసం నిర్దేశించిన అవసరమైన ప్యాకేజీలనే ఇన్‌స్టాల్ చేయండి. ఉదాహరణలు
Pythonలో `AzureCliCredential` మరియు .NETలో
`DefaultAzureCredential` ఉపయోగిస్తాయి. డిప్లాయ్ చేసిన అప్లికేషన్‌ల కోసం, managed
identityని స్పష్టంగా కాన్ఫిగర్ చేయండి. మోడల్ API కీ లేదా GitHub ఆధారం అవసరం లేదు.

## ఆఫ్‌లైన్ / లోకల్ ప్రొవైడర్‌లు

మీరు క్లౌడ్ సబ్‌స్క్రిప్షన్‌ను అసలు ఉపయోగించకూడదనుకుంటే, అనుకూలమైన ఓపెన్ మోడళ్లను మీ స్వంత పరికరంలో నేరుగా నడపవచ్చు:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft రూపొందించిన పరికరంలోనే నడిచే రన్‌టైమ్. ఇది ఉత్తమ ఎగ్జిక్యూషన్ ప్రొవైడర్‌ను ఆటోమేటిక్‌గా ఎంచుకుంటుంది (NPU, GPU లేదా CPU) మరియు OpenAI-అనుకూల ఎండ్‌పాయింట్‌ను అందిస్తుంది. అందువల్ల, ఈ కోర్సులోని చాలా నమూనా కోడ్‌ను స్వల్ప మార్పులతో మళ్లీ ఉపయోగించవచ్చు. ప్రారంభించడానికి చూడండి [Foundry Local డాక్యుమెంటేషన్‌ను](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) లేదా దీనితో ఇన్‌స్టాల్ చేయండి `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral, Gemma వంటి ఓపెన్ మోడళ్లను స్థానికంగా నడిపేందుకు ఇది ఒక ప్రసిద్ధ ప్రత్యామ్నాయం.

చూడండి [పాఠం 19: SLMలతో నిర్మించడం](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) రెండు ఎంపికలను ఉపయోగించే ప్రాయోగిక ఉదాహరణల కోసం.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->