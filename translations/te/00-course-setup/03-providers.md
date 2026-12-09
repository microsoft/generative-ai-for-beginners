# LLM ప్రొవైడర్‌ను ఎంచుకోవడం & కాన్ఫిగర్ చేయడం 🔑

అసైన్‌మెంట్‌లను **కూడా** ఒకటి లేదా అంతకంటే ఎక్కువ లార్జ్ లాంగ్వేజ్ మోడల్ (LLM) డిప్లాయ్‌మెంట్‌లతో పనిచేసేలా OpenAI, Azure లేదా Hugging Face వంటి మద్దతు ఉన్న సర్వీస్ ప్రొవైడర్ ద్వారా సెటప్ చేయవచ్చు. ఇవి ఒక _హోస్ట్ చేసిన ఎండ్‌పాయింట్‌ను_ (API) అందిస్తాయి; సరైన క్రెడెన్షియల్స్‌తో దీన్ని ప్రోగ్రామ్ ద్వారా యాక్సెస్ చేయవచ్చు (API కీ లేదా టోకెన్). ఈ కోర్సులో ఈ ప్రొవైడర్‌లను చర్చిస్తాము:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ప్రధాన GPT సిరీస్‌తో సహా విభిన్న మోడళ్ల కోసం.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) ఎంటర్‌ప్రైజ్ అవసరాలకు ప్రాధాన్యతనిచ్చే OpenAI మోడళ్ల కోసం
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft తదితర సంస్థల మోడళ్ల కోసం; ఎండ్‌పాయింట్ మద్దతు మేరకు Microsoft Entra ID లేదా రిసోర్స్ API కీ ఆథెంటికేషన్‌తో
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ఓపెన్ సోర్స్ మోడళ్లు మరియు ఇన్ఫరెన్స్ సర్వర్ కోసం
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) లేదా [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) క్లౌడ్ సబ్‌స్క్రిప్షన్ అవసరం లేకుండా మీ పరికరంలోనే మోడళ్లను పూర్తిగా ఆఫ్‌లైన్‌లో అమలు చేయాలనుకుంటే

**ఈ అభ్యాసాల కోసం మీరు మీ స్వంత ఖాతాలను ఉపయోగించాలి**. అసైన్‌మెంట్‌లు తప్పనిసరి కాదు, కాబట్టి మీ ఆసక్తుల ఆధారంగా ఒకటి, అన్నీ లేదా ఏ ప్రొవైడర్‌నూ సెటప్ చేయకూడదని ఎంచుకోవచ్చు. సైన్ అప్ కోసం కొన్ని సూచనలు:

| సైన్ అప్ | ఖర్చు | API కీ | ప్లేగ్రౌండ్ | వ్యాఖ్యలు |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ధరలు](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ప్రాజెక్ట్ ఆధారిత](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [కోడ్ అవసరం లేదు, వెబ్](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | అనేక మోడళ్లు అందుబాటులో ఉన్నాయి |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ధరలు](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK క్విక్‌స్టార్ట్](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio క్విక్‌స్టార్ట్](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [యాక్సెస్ కోసం ముందుగానే దరఖాస్తు చేయాలి](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ధరలు](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ప్రాజెక్ట్ సెటప్](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry ప్లేగ్రౌండ్](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure సబ్‌స్క్రిప్షన్ అవసరం; మోడల్/టూల్ ఛార్జీలు, ట్రయల్ అర్హత మరియు కోటాలను తనిఖీ చేయండి |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ధరలు](https://huggingface.co/pricing) | [యాక్సెస్ టోకెన్‌లు](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatలో పరిమిత మోడళ్లు ఉన్నాయి](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ఉచితం (మీ పరికరంలో అమలవుతుంది) | అవసరం లేదు | [లోకల్ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | పూర్తిగా ఆఫ్‌లైన్, OpenAIకి అనుకూలమైన ఎండ్‌పాయింట్ |
| | | | | |

వివిధ ప్రొవైడర్‌లతో ఉపయోగించేందుకు ఈ రిపోజిటరీని _కాన్ఫిగర్ చేయడానికి_ క్రింది సూచనలను అనుసరించండి. నిర్దిష్ట ప్రొవైడర్ అవసరమయ్యే అసైన్‌మెంట్‌ల ఫైల్ పేరులో ఈ ట్యాగ్‌లలో ఒకటి ఉంటుంది:

- `aoai` - Azure OpenAI ఎండ్‌పాయింట్, కీ అవసరం
- `oai` - OpenAI ఎండ్‌పాయింట్, కీ అవసరం
- `hf` - Hugging Face టోకెన్ అవసరం
- `githubmodels` - పాత ఫైల్ పేరు ప్రిఫిక్స్; మైగ్రేట్ చేసిన ఈ నమూనాలకు Microsoft Foundry Models ఎండ్‌పాయింట్ మరియు కీ అవసరం

మీరు ఒకటి, ఏదీ కాకుండా లేదా అన్ని ప్రొవైడర్‌లను కాన్ఫిగర్ చేయవచ్చు. క్రెడెన్షియల్స్ లేకపోతే సంబంధిత అసైన్‌మెంట్‌లు ఎర్రర్ ఇస్తాయి.

## సృష్టించండి: `.env` ఫైల్

మీరు ఇప్పటికే పైన ఉన్న సూచనలను చదివి, సంబంధిత ప్రొవైడర్‌తో సైన్ అప్ చేసి, అవసరమైన ఆథెంటికేషన్ క్రెడెన్షియల్స్‌ను పొందారని మేము భావిస్తున్నాము (API_KEY లేదా టోకెన్). Azure OpenAI విషయంలో, మీ వద్ద చెల్లుబాటు అయ్యే Azure OpenAI Service డిప్లాయ్‌మెంట్ కూడా ఉందని భావిస్తున్నాము (ఎండ్‌పాయింట్) అందులో చాట్ కంప్లీషన్ కోసం కనీసం ఒక GPT మోడల్ డిప్లాయ్ చేసి ఉండాలి.

తర్వాతి దశ మీ **లోకల్ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను** ఈ విధంగా కాన్ఫిగర్ చేయడం:

1. రూట్ ఫోల్డర్‌లో ఒక `.env.copy` ఫైల్ కోసం చూడండి; దాని కంటెంట్ ఇలా ఉండాలి:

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

2. క్రింది కమాండ్ ఉపయోగించి ఆ ఫైల్‌ను కాపీ చేయండి: `.env` ఈ ఫైల్ _gitignoreలో చేర్చబడింది_, దీనివల్ల రహస్యాలు సురక్షితంగా ఉంటాయి.

   ```bash
   cp .env.copy .env
   ```

3. విలువలను పూరించండి (కుడి వైపున ఉన్న ప్లేస్‌హోల్డర్‌లను భర్తీ చేయండి: `=`) తదుపరి విభాగంలో వివరించిన విధంగా.

4. (ఎంపిక) మీరు GitHub Codespaces ఉపయోగిస్తే, ఈ రిపోజిటరీతో అనుబంధించబడిన ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను _Codespaces సీక్రెట్‌లుగా_ సేవ్ చేసే ఎంపిక ఉంది. ఆ సందర్భంలో, మీరు లోకల్ .env ఫైల్‌ను సెటప్ చేయాల్సిన అవసరం ఉండదు. **అయితే, ఈ ఎంపిక GitHub Codespaces ఉపయోగించినప్పుడు మాత్రమే పనిచేస్తుందని గమనించండి.** దానికి బదులుగా Docker Desktop ఉపయోగిస్తే మీరు ఇప్పటికీ .env ఫైల్‌ను సెటప్ చేయాలి.

## విలువలు పూరించండి: `.env` ఫైల్

వేరియబుల్ పేర్లు దేనిని సూచిస్తాయో అర్థం చేసుకోవడానికి వాటిని క్లుప్తంగా పరిశీలిద్దాం:

| వేరియబుల్  | వివరణ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ఇది మీరు మీ ప్రొఫైల్‌లో సెటప్ చేసిన యూజర్ యాక్సెస్ టోకెన్ |
| OPENAI_API_KEY | ఇది Azure కాని OpenAI ఎండ్‌పాయింట్‌ల కోసం సర్వీస్‌ను ఉపయోగించడానికి అవసరమైన ఆథరైజేషన్ కీ |
| AZURE_OPENAI_API_KEY | ఇది ఆ సర్వీస్‌ను ఉపయోగించడానికి అవసరమైన ఆథరైజేషన్ కీ |
| AZURE_OPENAI_ENDPOINT | ఇది Azure OpenAI రిసోర్స్ కోసం డిప్లాయ్ చేసిన ఎండ్‌పాయింట్ |
| AZURE_OPENAI_DEPLOYMENT | ఇది _టెక్స్ట్ జనరేషన్_ మోడల్ డిప్లాయ్‌మెంట్ ఎండ్‌పాయింట్ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ఇది _టెక్స్ట్ ఎంబెడ్డింగ్స్_ మోడల్ డిప్లాయ్‌మెంట్ ఎండ్‌పాయింట్ |
| AZURE_INFERENCE_ENDPOINT | ఇది మీ Microsoft Foundry రిసోర్స్ యొక్క బేస్ ఎండ్‌పాయింట్ (ఉదా. `https://<resource-name>.services.ai.azure.com`), దీన్ని Microsoft Foundry Models కోసం ఉపయోగిస్తారు. నమూనాలు `/openai/v1/` దానికి జోడిస్తాయి |
| AZURE_INFERENCE_CREDENTIAL | ఇది మీ Microsoft Foundry ప్రాజెక్ట్‌కు సంబంధించిన API కీ |
| | |

గమనిక: చివరి రెండు Azure OpenAI వేరియబుల్స్ వరుసగా చాట్ కంప్లీషన్ (టెక్స్ట్ జనరేషన్) మరియు వెక్టర్ సెర్చ్ (ఎంబెడ్డింగ్స్) కోసం డిఫాల్ట్ మోడల్‌ను సూచిస్తాయి. వాటిని సెట్ చేసే సూచనలు సంబంధిత అసైన్‌మెంట్‌లలో ఉంటాయి.

## Azure OpenAIని కాన్ఫిగర్ చేయడం: పోర్టల్ నుంచి

> **గమనిక:** Azure OpenAI Service ఇప్పుడు [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)లో భాగం. రిసోర్స్‌లు, డిప్లాయ్‌మెంట్‌లు ఇప్పటికీ Azure Portalలో కనిపిస్తాయి, కానీ రోజువారీ మోడల్ నిర్వహణ (డిప్లాయ్‌మెంట్‌లు, ప్లేగ్రౌండ్, మానిటరింగ్) ఇప్పుడు పాత స్వతంత్ర "Azure OpenAI Studio"కు బదులుగా Foundry పోర్టల్‌లో జరుగుతుంది.

Azure OpenAI ఎండ్‌పాయింట్ మరియు కీ విలువలు [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) లో ఉంటాయి, కాబట్టి అక్కడి నుంచి ప్రారంభిద్దాం.

1. ఇక్కడికి వెళ్లండి: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. సైడ్‌బార్‌లోని **Keys and Endpoint** ఎంపికను క్లిక్ చేయండి (ఎడమవైపు మెను).
1. క్లిక్ చేయండి: **Show Keys** - మీకు ఇవి కనిపించాలి: KEY 1, KEY 2 మరియు Endpoint.
1. KEY 1 విలువను దీని కోసం ఉపయోగించండి: AZURE_OPENAI_API_KEY
1. Endpoint విలువను దీని కోసం ఉపయోగించండి: AZURE_OPENAI_ENDPOINT

తర్వాత, మనం డిప్లాయ్ చేసిన నిర్దిష్ట మోడళ్ల ఎండ్‌పాయింట్‌లు అవసరం.

1. Azure OpenAI రిసోర్స్ కోసం సైడ్‌బార్‌లోని **Model deployments** ఎంపికను క్లిక్ చేయండి (ఎడమవైపు మెను) అక్కడ కనిపించే ఎంపికను ఉపయోగించండి.
1. తెరుచుకున్న పేజీలో క్లిక్ చేయండి: **Go to Microsoft Foundry portal** (లేదా **Manage Deployments**, మీ రిసోర్స్ రకాన్ని బట్టి)

ఇది మిమ్మల్ని Microsoft Foundry పోర్టల్‌కు తీసుకెళ్తుంది; అక్కడ క్రింద వివరించిన విధంగా ఇతర విలువలను కనుగొంటాము.

## Azure OpenAIని కాన్ఫిగర్ చేయడం: Microsoft Foundry పోర్టల్ నుంచి

1. ఇక్కడికి వెళ్లండి: [Microsoft Foundry పోర్టల్](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **మీ రిసోర్స్ నుంచి** పైన వివరించిన విధంగా.
1. ప్రస్తుతం డిప్లాయ్ చేసిన మోడళ్లను చూడటానికి **Deployments** ట్యాబ్‌ను క్లిక్ చేయండి (సైడ్‌బార్, ఎడమవైపు) అక్కడ మోడళ్లు కనిపిస్తాయి.
1. మీకు కావలసిన మోడల్ డిప్లాయ్ చేయబడకపోతే, **Deploy model** ఉపయోగించి దీని నుంచి డిప్లాయ్ చేయండి: [మోడల్ కేటలాగ్](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. మీకు ఒక _టెక్స్ట్ జనరేషన్_ మోడల్ అవసరం - మా సిఫార్సు: **gpt-5-mini**
1. మీకు ఒక _టెక్స్ట్ ఎంబెడ్డింగ్_ మోడల్ అవసరం - మా సిఫార్సు **text-embedding-3-small**

ఇప్పుడు ఉపయోగించిన _Deployment name_ ప్రతిబింబించేలా ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను అప్‌డేట్ చేయండి. మీరు స్పష్టంగా మార్చకపోతే ఇది సాధారణంగా మోడల్ పేరుతో సమానంగా ఉంటుంది. ఉదాహరణకు, మీకు ఇలా ఉండవచ్చు:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**పూర్తయిన తర్వాత .env ఫైల్‌ను సేవ్ చేయడం మర్చిపోవద్దు**. ఇప్పుడు మీరు ఫైల్ నుంచి బయటకు వచ్చి, నోట్‌బుక్‌ను అమలు చేసే సూచనలకు తిరిగి వెళ్లవచ్చు.

## OpenAIని కాన్ఫిగర్ చేయడం: ప్రొఫైల్ నుంచి

మీ OpenAI API కీ మీ [OpenAI ఖాతా](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)లో ఉంటుంది. మీకు ఖాతా లేకపోతే, సైన్ అప్ చేసి API కీని సృష్టించవచ్చు. కీ పొందిన తర్వాత, దానితో `OPENAI_API_KEY` వేరియబుల్‌ను పూరించవచ్చు, అది ఉన్న ఫైల్: `.env` ఫైల్.

## Hugging Faceని కాన్ఫిగర్ చేయడం: ప్రొఫైల్ నుంచి

మీ Hugging Face టోకెన్ మీ ప్రొఫైల్‌లోని ఈ విభాగంలో ఉంటుంది: [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). వీటిని బహిరంగంగా పోస్ట్ చేయవద్దు లేదా పంచుకోవద్దు. బదులుగా, ఈ ప్రాజెక్ట్ ఉపయోగం కోసం కొత్త టోకెన్‌ను సృష్టించి, దాన్ని ఈ ఫైల్‌లో కాపీ చేయండి: `.env` ఫైల్‌లోని `HUGGING_FACE_API_KEY` వేరియబుల్ కింద. _గమనిక:_ సాంకేతికంగా ఇది API కీ కాదు, కానీ ఆథెంటికేషన్ కోసం ఉపయోగిస్తారు కాబట్టి స్థిరత్వం కోసం అదే పేరు పెట్టే పద్ధతిని అనుసరిస్తున్నాము.

## Microsoft Foundry Modelsని కాన్ఫిగర్ చేయడం: పోర్టల్ నుంచి

> **గమనిక:** Microsoft Foundry Models బహుళ ప్రొవైడర్‌ల మోడల్ కేటలాగ్‌ను అందిస్తుంది. వినియోగం తప్పనిసరిగా ఉచితం కాదు: సబ్‌స్క్రిప్షన్ బిల్లింగ్, మోడల్ ధరలు మరియు కోటాలను తనిఖీ చేయండి. ఇప్పటికే ఉన్న కోర్సు నమూనాలు రిసోర్స్ యొక్క ప్రామాణిక OpenAI SDKని ఈ ఎండ్‌పాయింట్ ద్వారా ఉపయోగిస్తాయి: `/openai/v1/` ఎండ్‌పాయింట్.

1. ఇక్కడికి వెళ్లండి: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) మరియు సృష్టించండి (లేదా తెరవండి) ఒక Foundry ప్రాజెక్ట్‌ను.
1. పరిశీలించండి: [మోడల్ కేటలాగ్](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) మరియు ఒక మోడల్‌ను డిప్లాయ్ చేయండి, ఉదాహరణకు `gpt-5-mini`.
1. ప్రాజెక్ట్ యొక్క **Overview** పేజీలో, కాపీ చేయండి: **ఎండ్‌పాయింట్** మరియు **API కీ**.
1. కీ విలువను దీని కోసం ఉపయోగించండి: `AZURE_INFERENCE_CREDENTIAL` మరియు రిసోర్స్ బేస్ URLను దీని కోసం ఉపయోగించండి: `AZURE_INFERENCE_ENDPOINT` మీ `.env` ఫైల్‌లో - కేవలం `https://<resource-name>.services.ai.azure.com`, ఎలాంటి `/models` లేదా `/api/projects/...` సఫిక్స్ లేకుండా. నమూనాలు `/openai/v1/` దానికి జోడించి, ఈ SDKని ఉపయోగిస్తాయి: `openai` SDK, కాబట్టి అదే ఎండ్‌పాయింట్ OpenAI మోడళ్లకు పనిచేస్తుంది (ఉదా. `gpt-5-mini`) మరియు ఇతర కేటలాగ్ మోడళ్లకు కూడా (ఉదా. `Llama-3.3-70B-Instruct`).

### పాఠం 17: కీ అవసరం లేని ఏజెంట్ సెటప్

[పాఠం 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ఉపయోగించేది **ప్రాజెక్ట్
ఎండ్‌పాయింట్**, పైన పేర్కొన్న రిసోర్స్ బేస్ URL కాదు. దీనికి Python 3.11+ (లేదా .NET 8
SDK), ఒక మోడల్ డిప్లాయ్‌మెంట్ మరియు ఈ పాత్ర కలిగిన Entra ఐడెంటిటీ అవసరం: **Foundry User** పాత్ర
(గతంలో **Azure AI User**) సరైన
స్కోప్‌లో. రిసోర్స్/డిప్లాయ్‌మెంట్ సృష్టికి అదనపు అనుమతులు అవసరం.
అనుసరించండి: [Foundry రిసోర్స్ క్విక్‌స్టార్ట్](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

అమలు చేయండి: `az login`, మీ సబ్‌స్క్రిప్షన్‌ను ఎంచుకుని, ఆపై పాఠం 17లోని
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ను కాపీ చేయండి: `.env` ఆ పాఠం డైరెక్టరీలో:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Frameworkను
కోర్సు అంతటా ఉపయోగించే ఎన్విరాన్‌మెంట్‌కు జోడించకుండా, పాఠం కోసం పిన్ చేసిన అవసరాలను ఇన్‌స్టాల్ చేయండి. ఉదాహరణలు Pythonలో `AzureCliCredential` మరియు
`DefaultAzureCredential` ను .NETలో ఉపయోగిస్తాయి. డిప్లాయ్ చేసిన అప్లికేషన్‌ల కోసం, నిర్వహిత
ఐడెంటిటీని స్పష్టంగా కాన్ఫిగర్ చేయండి. మోడల్ API కీ లేదా GitHub క్రెడెన్షియల్ అవసరం లేదు.

## ఆఫ్‌లైన్ / లోకల్ ప్రొవైడర్‌లు

మీరు క్లౌడ్ సబ్‌స్క్రిప్షన్‌ను అసలు ఉపయోగించకూడదనుకుంటే, అనుకూలమైన ఓపెన్ మోడళ్లను నేరుగా మీ స్వంత పరికరంలో అమలు చేయవచ్చు:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft యొక్క పరికరంలో పనిచేసే రన్‌టైమ్. ఇది ఉత్తమ ఎగ్జిక్యూషన్ ప్రొవైడర్‌ను స్వయంచాలకంగా ఎంచుకుంటుంది (NPU, GPU లేదా CPU) మరియు OpenAIకి అనుకూలమైన ఎండ్‌పాయింట్‌ను అందిస్తుంది, కాబట్టి ఈ కోర్సులోని చాలా నమూనా కోడ్‌ను స్వల్ప మార్పులతో తిరిగి ఉపయోగించవచ్చు. ప్రారంభించడానికి చూడండి: [Foundry Local డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) లేదా దీనితో ఇన్‌స్టాల్ చేయండి: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral మరియు Gemma వంటి ఓపెన్ మోడళ్లను లోకల్‌గా అమలు చేయడానికి ప్రసిద్ధ ప్రత్యామ్నాయం.

చూడండి: [పాఠం 19: SLMలతో నిర్మించడం](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) రెండు ఎంపికలను ఉపయోగించే ప్రయోగాత్మక ఉదాహరణల కోసం.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->