# టెక్స్ట్ జనరేషన్ అప్లికేషన్లను నిర్మించడం

[![టెక్స్ట్ జనరేషన్ అప్లికేషన్లను నిర్మించడం](../../../translated_images/te/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ఈ పాఠం వీడియోను చూడటానికి పై చిత్రాన్ని క్లిక్ చేయండి)_

ఈ పాఠ్యాంశంలో ఇప్పటివరకు ప్రాంప్ట్‌ల వంటి ముఖ్యమైన భావనలు, అలాగే "ప్రాంప్ట్ ఇంజినీరింగ్" అనే ప్రత్యేక విభాగం కూడా ఉన్నాయని మీరు తెలుసుకున్నారు. ChatGPT, Office 365, Microsoft Power Platform వంటి అనేక టూల్స్‌లో పనులను పూర్తి చేయడానికి ప్రాంప్ట్‌లను ఉపయోగించవచ్చు.

ఇలాంటి అనుభవాన్ని యాప్‌కు జోడించాలంటే, ప్రాంప్ట్‌లు, కంప్లీషన్‌లు వంటి భావనలను అర్థం చేసుకుని, ఉపయోగించడానికి ఒక లైబ్రరీని ఎంచుకోవాలి. ఈ అధ్యాయంలో మీరు నేర్చుకునేది అదే.

## పరిచయం

ఈ అధ్యాయంలో మీరు:

- openai లైబ్రరీ గురించి, దాని ప్రధాన భావనల గురించి నేర్చుకుంటారు.
- openai ఉపయోగించి టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మిస్తారు.
- టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మించడానికి ప్రాంప్ట్, టెంపరేచర్, టోకెన్‌లు వంటి భావనలను ఎలా ఉపయోగించాలో అర్థం చేసుకుంటారు.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి మీరు:

- టెక్స్ట్ జనరేషన్ యాప్ అంటే ఏమిటో వివరించగలరు.
- openai ఉపయోగించి టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మించగలరు.
- విభిన్న అవుట్‌పుట్‌ల కోసం మీ యాప్ ఎక్కువ లేదా తక్కువ టోకెన్‌లను ఉపయోగించేలా కాన్ఫిగర్ చేయగలరు, అలాగే టెంపరేచర్‌ను మార్చగలరు.

## టెక్స్ట్ జనరేషన్ యాప్ అంటే ఏమిటి?

సాధారణంగా మీరు యాప్‌ను నిర్మించినప్పుడు, దానికి కింది వాటిలాంటి ఏదో ఒక ఇంటర్‌ఫేస్ ఉంటుంది:

- కమాండ్ ఆధారిత ఇంటర్‌ఫేస్. కన్సోల్ యాప్‌లు సాధారణంగా మీరు కమాండ్‌ను టైప్ చేస్తే ఒక పనిని నిర్వహించే యాప్‌లు. ఉదాహరణకు, `git` ఒక కమాండ్ ఆధారిత యాప్.
- యూజర్ ఇంటర్‌ఫేస్ (UI). కొన్ని యాప్‌లకు గ్రాఫికల్ యూజర్ ఇంటర్‌ఫేస్‌లు (GUIs) ఉంటాయి. వాటిలో మీరు బటన్‌లను క్లిక్ చేయవచ్చు, టెక్స్ట్‌ను నమోదు చేయవచ్చు, ఎంపికలను ఎంచుకోవచ్చు తదితర పనులు చేయవచ్చు.

### కన్సోల్, UI యాప్‌లకు పరిమితులు ఉంటాయి

మీరు కమాండ్‌ను టైప్ చేసే కమాండ్ ఆధారిత యాప్‌తో దీన్ని పోల్చి చూడండి:

- **ఇది పరిమితమైనది**. మీరు ఏ కమాండ్‌నైనా టైప్ చేయలేరు; యాప్ మద్దతిచ్చే కమాండ్‌లను మాత్రమే ఉపయోగించగలరు.
- **భాషకు ప్రత్యేకమైనది**. కొన్ని యాప్‌లు అనేక భాషలకు మద్దతిస్తాయి. అయితే, మరిన్ని భాషలకు మద్దతు జోడించగలిగినప్పటికీ, యాప్‌ను అప్రమేయంగా ఒక నిర్దిష్ట భాష కోసం నిర్మిస్తారు.

### టెక్స్ట్ జనరేషన్ యాప్‌ల ప్రయోజనాలు

అయితే టెక్స్ట్ జనరేషన్ యాప్ ఎలా భిన్నంగా ఉంటుంది?

టెక్స్ట్ జనరేషన్ యాప్‌లో మీకు మరింత సౌలభ్యం ఉంటుంది; మీరు నిర్దిష్ట కమాండ్‌లకు లేదా ఒక ఇన్‌పుట్ భాషకు పరిమితం కారు. బదులుగా, యాప్‌తో సంభాషించడానికి సహజ భాషను ఉపయోగించవచ్చు. మరో ప్రయోజనం ఏమిటంటే, మీరు విస్తారమైన సమాచారంపై శిక్షణ పొందిన డేటా మూలంతో సంభాషిస్తున్నారు. దీనికి భిన్నంగా, సంప్రదాయ యాప్ డేటాబేస్‌లో ఉన్న సమాచారానికే పరిమితం కావచ్చు.

### టెక్స్ట్ జనరేషన్ యాప్‌తో నేను ఏమి నిర్మించగలను?

మీరు అనేక రకాల అప్లికేషన్లను నిర్మించవచ్చు. ఉదాహరణకు:

- **చాట్‌బాట్**. మీ కంపెనీ, దాని ఉత్పత్తులు వంటి అంశాలపై ప్రశ్నలకు సమాధానమిచ్చే చాట్‌బాట్ మంచి ఎంపిక కావచ్చు.
- **సహాయక అప్లికేషన్**. టెక్స్ట్‌ను సంక్షిప్తీకరించడం, దాని నుంచి అంతర్దృష్టులను పొందడం, రెజ్యూమేల వంటి టెక్స్ట్‌ను రూపొందించడం తదితర పనులను LLMలు బాగా చేయగలవు.
- **కోడ్ అసిస్టెంట్**. మీరు ఉపయోగించే భాషా నమూనాను బట్టి, కోడ్ రాయడంలో సహాయపడే కోడ్ అసిస్టెంట్‌ను నిర్మించవచ్చు. ఉదాహరణకు, కోడ్ రాయడానికి GitHub Copilotతో పాటు ChatGPT వంటి ఉత్పత్తులను కూడా ఉపయోగించవచ్చు.

## నేను ఎలా ప్రారంభించగలను?

ముందుగా మీరు LLMతో అనుసంధానించే మార్గాన్ని కనుగొనాలి. సాధారణంగా దీనికి కింది రెండు విధానాలు ఉంటాయి:

- APIని ఉపయోగించడం. ఇందులో మీరు మీ ప్రాంప్ట్‌తో వెబ్ రిక్వెస్ట్‌లను రూపొందించి, ప్రతిగా ఉత్పత్తి చేసిన టెక్స్ట్‌ను పొందుతారు.
- లైబ్రరీని ఉపయోగించడం. లైబ్రరీలు API కాల్‌లను అంతర్గతంగా నిర్వహించి, వాటిని ఉపయోగించడం సులభతరం చేస్తాయి.

## లైబ్రరీలు/SDKలు

LLMలతో పనిచేయడానికి ప్రసిద్ధమైన కొన్ని లైబ్రరీలు ఉన్నాయి, ఉదాహరణకు:

- **openai**, ఈ లైబ్రరీ మీ మోడల్‌కు కనెక్ట్ కావడాన్ని, ప్రాంప్ట్‌లను పంపడాన్ని సులభతరం చేస్తుంది.

అలాగే మరింత ఉన్నత స్థాయిలో పనిచేసే లైబ్రరీలు కూడా ఉన్నాయి, ఉదాహరణకు:

- **Langchain**. Langchain బాగా ప్రసిద్ధి చెందింది మరియు Pythonకు మద్దతిస్తుంది.
- **Semantic Kernel**. Semantic Kernel అనేది Microsoft రూపొందించిన లైబ్రరీ. ఇది C#, Python, Java భాషలకు మద్దతిస్తుంది.

## openai ఉపయోగించి మొదటి యాప్

మన మొదటి యాప్‌ను ఎలా నిర్మించవచ్చో, ఏ లైబ్రరీలు అవసరమో, ఎంత పని అవసరమో తదితర విషయాలను చూద్దాం.

### openaiని ఇన్‌స్టాల్ చేయడం

OpenAI లేదా Azure OpenAIతో సంభాషించడానికి అనేక లైబ్రరీలు అందుబాటులో ఉన్నాయి. C#, Python, JavaScript, Java వంటి అనేక ప్రోగ్రామింగ్ భాషలను కూడా ఉపయోగించవచ్చు. మనం `openai` Python లైబ్రరీని ఎంచుకున్నాం, కాబట్టి దాన్ని ఇన్‌స్టాల్ చేయడానికి `pip` ఉపయోగిస్తాం.

```bash
pip install openai
```

### రిసోర్స్‌ను సృష్టించడం

మీరు కింది దశలను పూర్తి చేయాలి:

- Azureలో ఖాతాను సృష్టించండి [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAIకి యాక్సెస్ పొందండి. ఇక్కడికి వెళ్లి [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) యాక్సెస్ కోసం అభ్యర్థించండి.

  > [!NOTE]
  > ఇది రాసే సమయానికి, Azure OpenAIకి యాక్సెస్ కోసం మీరు దరఖాస్తు చేసుకోవాలి.

- Pythonను ఇన్‌స్టాల్ చేయండి <https://www.python.org/>
- Azure OpenAI Service రిసోర్స్‌ను సృష్టించి ఉండాలి. ఎలా చేయాలో తెలుసుకోవడానికి ఈ గైడ్‌ను చూడండి: [రిసోర్స్‌ను సృష్టించడం](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API కీ మరియు ఎండ్‌పాయింట్‌ను కనుగొనడం

ఈ దశలో, ఏ API కీని ఉపయోగించాలో మీ `openai` లైబ్రరీకి తెలియజేయాలి. మీ API కీని కనుగొనడానికి, మీ Azure OpenAI రిసోర్స్‌లోని "Keys and Endpoint" విభాగానికి వెళ్లి "Key 1" విలువను కాపీ చేయండి.

![Azure Portalలోని Keys and Endpoint రిసోర్స్ బ్లేడ్](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ఇప్పుడు మీరు ఈ సమాచారాన్ని కాపీ చేశారు కాబట్టి, దాన్ని ఉపయోగించమని లైబ్రరీలకు సూచిద్దాం.

> [!NOTE]
> మీ API కీని కోడ్‌కు వేరుగా ఉంచడం మంచిది. ఎన్విరాన్‌మెంట్ వేరియబుల్స్ ఉపయోగించి మీరు అలా చేయవచ్చు.
>
> - ఎన్విరాన్‌మెంట్ వేరియబుల్ `OPENAI_API_KEY` ను మీ API కీకి సెట్ చేయండి.
>   `export OPENAI_API_KEY='sk-...'`

### Azure కాన్ఫిగరేషన్‌ను సెటప్ చేయడం

మీరు Azure OpenAIని ఉపయోగిస్తుంటే (ఇప్పుడు Microsoft Foundryలో భాగం), కాన్ఫిగరేషన్‌ను ఇలా సెటప్ చేయండి. మనం ప్రామాణిక `OpenAI` క్లయింట్‌ను Azure OpenAI `/openai/v1/` ఎండ్‌పాయింట్‌కు సూచించేలా ఉపయోగిస్తాం. ఇది Responses APIతో పనిచేస్తుంది మరియు దీనికి `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

పైన మనం కింది వాటిని సెట్ చేస్తున్నాం:

- `api_key`, ఇది Azure Portal లేదా Microsoft Foundry పోర్టల్‌లో కనిపించే మీ API కీ.
- `base_url`, ఇది మీ Foundry రిసోర్స్ ఎండ్‌పాయింట్, దీనికి `/openai/v1/` జోడించబడుతుంది. స్థిరమైన v1 ఎండ్‌పాయింట్ OpenAI, Azure OpenAI రెండింటిలోనూ పనిచేస్తుంది; దీనికి `api_version` నిర్వహణ అవసరం లేదు.

> [!NOTE] > `os.environ` ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను చదువుతుంది. దీన్ని ఉపయోగించి `AZURE_OPENAI_API_KEY` మరియు `AZURE_OPENAI_ENDPOINT`వంటి ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను చదవవచ్చు. ఈ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను మీ టెర్మినల్‌లో లేదా ఇలాంటి లైబ్రరీని ఉపయోగించి సెట్ చేయండి: `dotenv`.

## టెక్స్ట్‌ను రూపొందించడం

టెక్స్ట్‌ను రూపొందించడానికి Responses APIని `responses.create` మెథడ్ ద్వారా ఉపయోగించాలి. ఇక్కడ ఒక ఉదాహరణ ఉంది:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

పై కోడ్‌లో, మనం ఒక response‌ను సృష్టించి, ఉపయోగించాలనుకుంటున్న model‌ను మరియు prompt‌ను అందిస్తాము. ఆపై రూపొందించిన టెక్స్ట్‌ను దీని ద్వారా ప్రింట్ చేస్తాము `response.output_text`.

### బహుళ-టర్న్ సంభాషణలు

Responses API ఒకే టర్న్‌లో టెక్స్ట్ రూపొందించడానికి, బహుళ-టర్న్ చాట్‌బాట్‌లకు కూడా బాగా సరిపోతుంది - మీరు సందేశాల జాబితాను ఇక్కడ అందిస్తారు `input` సంభాషణను నిర్మించడానికి:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

ఈ కార్యాచరణ గురించి మరిన్ని వివరాలు రాబోయే అధ్యాయంలో ఉంటాయి.

## అభ్యాసం - మీ మొదటి టెక్స్ట్ జనరేషన్ యాప్

ఇప్పుడు మనం openaiని ఎలా సెటప్ చేసి కాన్ఫిగర్ చేయాలో తెలుసుకున్నాం. మీ మొదటి టెక్స్ట్ జనరేషన్ యాప్‌ను నిర్మించే సమయం వచ్చింది. మీ యాప్‌ను నిర్మించడానికి ఈ దశలను అనుసరించండి:

1. వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించి openaiని ఇన్‌స్టాల్ చేయండి:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > మీరు Windows ఉపయోగిస్తుంటే, దీన్ని టైప్ చేయండి `venv\Scripts\activate` దీనికి బదులుగా `source venv/bin/activate`.

   > [!NOTE]
   > మీ Azure OpenAI కీని కనుగొనడానికి ఇక్కడికి వెళ్లండి [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) మరియు దీని కోసం వెతకండి `Open AI` మరియు దీన్ని ఎంచుకోండి `Open AI resource` ఆపై దీన్ని ఎంచుకోండి `Keys and Endpoint` మరియు దీని `Key 1` విలువను కాపీ చేయండి.

1. ఒక _app.py_ ఫైల్‌ను సృష్టించి, దానికి కింది కోడ్‌ను ఇవ్వండి:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > మీరు సాధారణ OpenAIని ఉపయోగిస్తుంటే (Azure కాదు), దీన్ని ఉపయోగించండి `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (లేకుండా `base_url`) మరియు దీనివంటి model పేరును అందించండి `gpt-5-mini` deployment పేరుకు బదులుగా.

   మీకు కింది విధమైన అవుట్‌పుట్ కనిపించాలి:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## వేర్వేరు అవసరాల కోసం వేర్వేరు రకాల prompts

ఇప్పుడు మీరు prompt ఉపయోగించి టెక్స్ట్‌ను ఎలా రూపొందించాలో చూశారు. వేర్వేరు రకాల టెక్స్ట్‌ను రూపొందించడానికి సవరించగల ఒక ప్రోగ్రామ్ కూడా మీ వద్ద పనిచేస్తోంది.

అన్ని రకాల పనుల కోసం prompts ఉపయోగించవచ్చు. ఉదాహరణకు:

- **ఒక రకమైన టెక్స్ట్‌ను రూపొందించడం**. ఉదాహరణకు, మీరు పద్యం, క్విజ్ కోసం ప్రశ్నలు మొదలైనవాటిని రూపొందించవచ్చు.
- **సమాచారాన్ని వెతకడం**. 'వెబ్ డెవలప్‌మెంట్‌లో CORS అంటే ఏమిటి?' వంటి ప్రశ్నలతో సమాచారం కోసం prompts ఉపయోగించవచ్చు.
- **కోడ్‌ను రూపొందించడం**. కోడ్‌ను రూపొందించడానికి prompts ఉపయోగించవచ్చు. ఉదాహరణకు, ఇమెయిల్‌లను ధృవీకరించడానికి regular expression‌ను రూపొందించవచ్చు లేదా వెబ్ యాప్ వంటి పూర్తి ప్రోగ్రామ్‌ను కూడా రూపొందించవచ్చు.

## మరింత ఆచరణాత్మక ఉపయోగం: ఒక రెసిపీ జనరేటర్

మీ ఇంట్లో కొన్ని పదార్థాలు ఉన్నాయని, వాటితో ఏదైనా వండాలనుకుంటున్నారని ఊహించుకోండి. దానికి మీకు ఒక రెసిపీ అవసరం. రెసిపీలను కనుగొనడానికి సెర్చ్ ఇంజిన్‌ను లేదా LLMను ఉపయోగించవచ్చు.

మీరు ఈ విధంగా prompt రాయవచ్చు:

> "ఈ పదార్థాలతో వండగల వంటకానికి 5 రెసిపీలను చూపించండి: చికెన్, బంగాళాదుంపలు, క్యారెట్లు. ప్రతి రెసిపీలో ఉపయోగించే అన్ని పదార్థాలను జాబితా చేయండి"

పై prompt‌కు మీకు ఇలాంటి ప్రతిస్పందన రావచ్చు:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

ఈ ఫలితం బాగుంది, ఏమి వండాలో నాకు తెలుసు. ఈ దశలో ఉపయోగపడే మెరుగుదలలు ఇవి:

- నాకు నచ్చని లేదా నాకు అలర్జీ కలిగించే పదార్థాలను తొలగించడం.
- ఇంట్లో అన్ని పదార్థాలు లేకపోతే ఉపయోగపడేలా షాపింగ్ జాబితాను రూపొందించడం.

పై అవసరాల కోసం, మరో prompt‌ను జోడిద్దాం:

> "నాకు వెల్లుల్లి అలర్జీ ఉంది కాబట్టి, దాన్ని కలిగి ఉన్న రెసిపీలను తొలగించి వాటి స్థానంలో వేరేవి ఇవ్వండి. అలాగే, నా ఇంట్లో ఇప్పటికే చికెన్, బంగాళాదుంపలు, క్యారెట్లు ఉన్నాయని పరిగణనలోకి తీసుకుని, రెసిపీల కోసం షాపింగ్ జాబితాను రూపొందించండి."

ఇప్పుడు మీకు కొత్త ఫలితం వచ్చింది, అదేమిటంటే:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

అవి మీ ఐదు రెసిపీలు. వాటిలో వెల్లుల్లి ప్రస్తావన లేదు. అలాగే, మీ ఇంట్లో ఇప్పటికే ఉన్న పదార్థాలను పరిగణనలోకి తీసుకున్న షాపింగ్ జాబితా కూడా ఉంది.

## అభ్యాసం - ఒక రెసిపీ జనరేటర్‌ను నిర్మించడం

ఇప్పుడు మనం ఒక సందర్భాన్ని పరిశీలించాం. చూపించిన సందర్భానికి సరిపోయే కోడ్‌ను రాద్దాం. దానికి ఈ దశలను అనుసరించండి:

1. ఇప్పటికే ఉన్న _app.py_ ఫైల్‌ను ప్రారంభ బిందువుగా ఉపయోగించండి
1. ఈ `prompt` variableను కనుగొని, దాని కోడ్‌ను కింది విధంగా మార్చండి:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ఇప్పుడు మీరు కోడ్‌ను అమలు చేస్తే, ఇలాంటి అవుట్‌పుట్ కనిపించాలి:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > గమనిక: మీ LLM నిర్ణీత ఫలితాన్నే ఇవ్వదు, కాబట్టి మీరు ప్రోగ్రామ్‌ను అమలు చేసిన ప్రతిసారీ వేర్వేరు ఫలితాలు రావచ్చు.

   బాగుంది, దీన్ని ఎలా మెరుగుపరచవచ్చో చూద్దాం. పదార్థాలు మరియు రెసిపీల సంఖ్యను సులభంగా మార్చగలిగేలా కోడ్‌ను అనువైనదిగా చేయాలి.

1. కోడ్‌ను కింది విధంగా మార్చుదాం:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   కోడ్‌ను పరీక్ష కోసం అమలు చేస్తే, అది ఇలా కనిపించవచ్చు:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ఫిల్టర్ మరియు షాపింగ్ జాబితాను జోడించి మెరుగుపరచడం

ఇప్పుడు మన వద్ద రెసిపీలను రూపొందించగల యాప్ పనిచేస్తోంది. రెసిపీల సంఖ్యతో పాటు ఉపయోగించే పదార్థాల కోసం కూడా ఇది వినియోగదారు ఇన్‌పుట్‌లపై ఆధారపడుతుంది కాబట్టి అనువుగా ఉంటుంది.

దీన్ని మరింత మెరుగుపరచడానికి, మనం కింది వాటిని జోడించాలనుకుంటున్నాం:

- **పదార్థాలను ఫిల్టర్ చేసి తొలగించడం**. మనకు నచ్చని లేదా అలర్జీ కలిగించే పదార్థాలను ఫిల్టర్ చేసి తొలగించగలగాలి. ఇందుకోసం ఇప్పటికే ఉన్న prompt‌ను సవరించి, దాని చివరలో ఇలా ఒక ఫిల్టర్ షరతును జోడించవచ్చు:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  పైన, మనం దీన్ని జోడిస్తున్నాం `{filter}` prompt చివరలో, అలాగే వినియోగదారు నుంచి ఫిల్టర్ విలువను కూడా స్వీకరిస్తున్నాం.

  ఇప్పుడు ప్రోగ్రామ్‌ను అమలు చేసేటప్పుడు ఇచ్చే ఉదాహరణ ఇన్‌పుట్ ఇలా ఉండవచ్చు:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  మీరు చూడగలిగినట్లుగా, పాలు ఉన్న అన్ని రెసిపీలు ఫిల్టర్ చేసి తొలగించబడ్డాయి. కానీ మీకు లాక్టోస్ అసహనం ఉంటే, చీజ్ ఉన్న రెసిపీలను కూడా తొలగించాలనుకోవచ్చు. కాబట్టి స్పష్టంగా చెప్పడం అవసరం.

- **షాపింగ్ జాబితాను రూపొందించడం**. ఇంట్లో ఇప్పటికే ఉన్న వాటిని పరిగణనలోకి తీసుకుని షాపింగ్ జాబితాను రూపొందించాలనుకుంటున్నాం.

  ఈ కార్యాచరణ కోసం మనం అన్నింటినీ ఒకే prompt‌లో పరిష్కరించడానికి ప్రయత్నించవచ్చు లేదా రెండు prompts‌గా విభజించవచ్చు. రెండో విధానాన్ని ప్రయత్నిద్దాం. ఇక్కడ మరో prompt‌ను జోడించాలని సూచిస్తున్నాం, కానీ అది పనిచేయాలంటే మొదటి prompt ఫలితాన్ని రెండో prompt‌కు సందర్భంగా జోడించాలి.

  మొదటి prompt ఫలితాన్ని ప్రింట్ చేసే కోడ్ భాగాన్ని కనుగొని, దాని కింద ఈ కోడ్‌ను జోడించండి:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  కింది విషయాలను గమనించండి:

  1. మొదటి prompt ఫలితాన్ని కొత్త prompt‌కు జోడించడం ద్వారా మనం కొత్త prompt‌ను నిర్మిస్తున్నాం:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. మనం కొత్త request చేస్తున్నాం, అయితే మొదటి prompt‌లో కోరిన tokens సంఖ్యను కూడా పరిగణనలోకి తీసుకుంటున్నాం. కాబట్టి ఈసారి `max_output_tokens` విలువ 1200 అని చెబుతున్నాం.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     ఈ కోడ్‌ను అమలు చేస్తే, ఇప్పుడు మనకు కింది అవుట్‌పుట్ వస్తుంది:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## మీ సెటప్‌ను మెరుగుపరచండి

ఇప్పటివరకు మన వద్ద పనిచేసే కోడ్ ఉంది, కానీ దాన్ని మరింత మెరుగుపరచడానికి కొన్ని మార్పులు చేయాలి. మనం చేయాల్సిన కొన్ని పనులు:

- **రహస్యాలను కోడ్ నుంచి వేరు చేయండి**, ఉదాహరణకు API కీ. రహస్యాలను కోడ్‌లో ఉంచకూడదు; వాటిని సురక్షితమైన ప్రదేశంలో నిల్వ చేయాలి. రహస్యాలను కోడ్ నుంచి వేరు చేయడానికి, ఎన్విరాన్‌మెంట్ వేరియబుల్స్ మరియు ఇలాంటి లైబ్రరీలను ఉపయోగించి `python-dotenv` వాటిని ఒక ఫైల్ నుంచి లోడ్ చేయవచ్చు. కోడ్‌లో అది ఇలా ఉంటుంది:

  1. ఒక `.env` ఫైల్‌ను ఈ కంటెంట్‌తో సృష్టించండి:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > గమనిక: Microsoft Foundryలోని Azure OpenAI కోసం, బదులుగా ఈ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను సెట్ చేయాలి:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     కోడ్‌లో ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను ఇలా లోడ్ చేయవచ్చు:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **టోకెన్ పొడవు గురించి ఒక మాట**. మనకు కావలసిన టెక్స్ట్‌ను రూపొందించడానికి ఎన్ని టోకెన్లు అవసరమో పరిగణించాలి. టోకెన్లకు డబ్బు ఖర్చవుతుంది, కాబట్టి సాధ్యమైన చోట వాటిని పొదుపుగా ఉపయోగించడానికి ప్రయత్నించాలి. ఉదాహరణకు, తక్కువ టోకెన్లు ఉపయోగించేలా ప్రాంప్ట్‌ను రూపొందించగలమా?

  ఉపయోగించే టోకెన్ల సంఖ్యను మార్చడానికి, మీరు `max_output_tokens` పారామీటర్‌ను ఉపయోగించవచ్చు. ఉదాహరణకు, 100 టోకెన్లు ఉపయోగించాలంటే ఇలా చేయాలి:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **టెంపరేచర్‌తో ప్రయోగాలు**. టెంపరేచర్ గురించి ఇప్పటివరకు మనం ప్రస్తావించలేదు, కానీ అది మన ప్రోగ్రామ్ పనితీరును ప్రభావితం చేసే ముఖ్యమైన అంశం. టెంపరేచర్ విలువ ఎక్కువగా ఉంటే అవుట్‌పుట్ మరింత యాదృచ్ఛికంగా ఉంటుంది. దీనికి విరుద్ధంగా, టెంపరేచర్ విలువ తక్కువగా ఉంటే అవుట్‌పుట్‌ను మరింత సులభంగా ఊహించవచ్చు. మీ అవుట్‌పుట్‌లో వైవిధ్యం కావాలా వద్దా అని ఆలోచించండి.

  టెంపరేచర్‌ను మార్చడానికి, మీరు `temperature` పారామీటర్‌ను ఉపయోగించవచ్చు. ఉదాహరణకు, 0.5 టెంపరేచర్ ఉపయోగించాలంటే ఇలా చేయాలి:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > గమనిక: విలువ 1.0కి దగ్గరగా ఉన్న కొద్దీ అవుట్‌పుట్‌లో వైవిధ్యం ఎక్కువగా ఉంటుంది.

- **రీజనింగ్ మోడళ్లలో ఇది ఉపయోగించబడదు: `temperature`**. ఇది 2026లో జరిగిన ఒక ముఖ్యమైన మార్పు. ప్రస్తుతం Microsoft Foundryలో ఉన్న, వినియోగ విరమణకు గురికాని మోడళ్లు **రీజనింగ్ మోడళ్లు** (GPT-5 కుటుంబం, o-series) - మరియు అవి **మద్దతు ఇవ్వవు: `temperature` లేదా `top_p`** (అలాగే దీనికీ కాదు: `max_tokens`; దీనిని ఉపయోగించండి: `max_output_tokens`). మీరు `temperature` ను దీనికి పంపితే: `gpt-5-mini` మీకు "parameter not supported" అనే ఎర్రర్ వస్తుంది. కాబట్టి పైన ఉన్న టెంపరేచర్ ఉదాహరణను ప్రయత్నించడానికి, ఇప్పటికీ శాంప్లింగ్ నియంత్రణలకు మద్దతు ఇచ్చే మోడల్‌ను ఎంచుకోండి - ఉదాహరణకు ఓపెన్ **Llama** మోడల్, ఉదాహరణకు `Llama-3.3-70B-Instruct` దీనిలోని [Microsoft Foundry మోడల్ కేటలాగ్](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), దీన్ని Foundry Models ద్వారా కాల్ చేయవచ్చు / Azure AI Inference ఎండ్‌పాయింట్ (దీని మాదిరిగానే `githubmodels-*` నమూనాలు). GPT-5 వంటి రీజనింగ్ మోడళ్లలో అవుట్‌పుట్‌ను వేరే విధంగా నిర్దేశిస్తారు:
  - **ప్రాంప్ట్ ఇంజినీరింగ్** - స్పష్టమైన సూచనలు, ఉదాహరణలు మరియు నిర్మిత అవుట్‌పుట్ (ఈ పాఠాన్ని చూడండి: [04 - ప్రాంప్ట్ ఇంజినీరింగ్](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) గతంలో శాంప్లింగ్ నియంత్రణలు చేసిన పనిని ఇవి చేస్తాయి.
  - **రీజనింగ్ నియంత్రణలు** - రీజనింగ్ ప్రయత్నం వంటి పారామీటర్లు/వెర్బాసిటీ రీజనింగ్ లోతు, జాప్యం మరియు ఖర్చు మధ్య సమతుల్యతను నిర్ణయిస్తాయి.

  సంక్షిప్తంగా: `temperature`/`top_p` ఇంకా అనేక మోడళ్లలో చెల్లుబాటు అవుతాయి (Llama, Mistral, Phi మరియు GPT-4.x కుటుంబం - అయితే GPT-4.x వినియోగ విరమణ దశలో ఉంది), కానీ GPT-5 వంటి రీజనింగ్ మోడళ్లలో ప్రాంప్ట్ ఇంజినీరింగ్ + రీజనింగ్ నియంత్రణల వైపు మార్పు జరుగుతోంది.

## అసైన్‌మెంట్

ఈ అసైన్‌మెంట్ కోసం మీరు ఏమి నిర్మించాలో ఎంచుకోవచ్చు.

ఇక్కడ కొన్ని సూచనలు ఉన్నాయి:

- రెసిపీ జనరేటర్ యాప్‌ను మరింత మెరుగుపరచడానికి మార్పులు చేయండి. టెంపరేచర్ విలువలు మరియు ప్రాంప్ట్‌లతో ప్రయోగాలు చేసి, మీరు ఏమి రూపొందించగలరో చూడండి.
- ఒక "స్టడీ బడ్డీ"ని నిర్మించండి. ఈ యాప్ Python వంటి అంశం గురించి ప్రశ్నలకు సమాధానాలు ఇవ్వగలగాలి. ఉదాహరణకు, "Pythonలో ఒక నిర్దిష్ట అంశం అంటే ఏమిటి?" వంటి ప్రాంప్ట్‌లను ఉపయోగించవచ్చు లేదా ఒక అంశానికి సంబంధించిన కోడ్‌ను చూపించమని అడగవచ్చు.
- హిస్టరీ బాట్: చరిత్రకు జీవం పోయండి. ఒక చారిత్రక వ్యక్తిగా వ్యవహరించమని బాట్‌కు సూచించి, ఆ వ్యక్తి జీవితం మరియు కాలం గురించి ప్రశ్నలు అడగండి.

## పరిష్కారం

### స్టడీ బడ్డీ

కింద ఒక ప్రారంభ ప్రాంప్ట్ ఉంది. దాన్ని ఎలా ఉపయోగించవచ్చో, మీకు నచ్చిన విధంగా ఎలా మార్చవచ్చో చూడండి.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### హిస్టరీ బాట్

మీరు ఉపయోగించగల కొన్ని ప్రాంప్ట్‌లు ఇక్కడ ఉన్నాయి:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## జ్ఞాన పరీక్ష

టెంపరేచర్ భావన ఏమి చేస్తుంది?

1. అది అవుట్‌పుట్ ఎంత యాదృచ్ఛికంగా ఉంటుందో నియంత్రిస్తుంది.
1. అది ప్రతిస్పందన పరిమాణాన్ని నియంత్రిస్తుంది.
1. అది ఎన్ని టోకెన్లు ఉపయోగించబడతాయో నియంత్రిస్తుంది.

## 🚀 సవాలు

అసైన్‌మెంట్‌పై పనిచేస్తున్నప్పుడు టెంపరేచర్‌ను మార్చి చూడండి; దాన్ని 0, 0.5 మరియు 1కి సెట్ చేసి ప్రయత్నించండి. 0 వద్ద వైవిధ్యం అతి తక్కువగా, 1 వద్ద అతి ఎక్కువగా ఉంటుందని గుర్తుంచుకోండి. మీ యాప్‌కు ఏ విలువ ఉత్తమంగా పనిచేస్తుంది?

## బాగా చేశారు! మీ అభ్యాసాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మా [జనరేటివ్ AI లెర్నింగ్ కలెక్షన్‌ను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) చూడండి, తద్వారా మీ జనరేటివ్ AI జ్ఞానాన్ని మరింత పెంచుకోవచ్చు!

7వ పాఠానికి వెళ్లండి, అక్కడ మనం ఎలా చేయాలో చూస్తాం: [చాట్ అప్లికేషన్‌లను నిర్మించడం](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->